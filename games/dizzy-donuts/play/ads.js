// AdMob for the iPhone app, using @capacitor-community/admob.
// The game calls window.ddAds.interstitial() at a break (after the player taps a button on the
// win or game-over screen, every 3rd time) and window.ddAds.rewarded() for "Watch ad to continue".
// On the web (no Capacitor), this file does nothing and the game runs without ads.
//
// Every call here ALWAYS finishes, so the game can never get stuck waiting on an ad:
//   - no ad ready                               -> tries to load one for up to 6 seconds, then gives up
//   - showing it fails                          -> finishes straight away
//   - the ad doesn't appear within 6 seconds    -> gives up and finishes
//   - the ad appears                            -> finishes when the player closes it
//   - the ad appears but never reports closing  -> finishes after 2 minutes as a last resort
(function () {
  const Cap = window.Capacitor;
  if (!Cap || !Cap.isNativePlatform || !Cap.isNativePlatform()) return;
  const AdMob = (Cap.Plugins && Cap.Plugins.AdMob) || Cap.registerPlugin("AdMob");
  const cfg = window.DD_ADS || {};
  const START_LIMIT = 6000;   // ms to wait for an ad to appear on screen
  const CLOSE_LIMIT = 120000; // ms to wait for a showing ad to report it closed

  const ready = AdMob.initialize({
    initializeForTesting: !!cfg.testing,
    tagForChildDirectedTreatment: !!cfg.childDirected,
    tagForUnderAgeOfConsent: !!cfg.childDirected,
    maxAdContentRating: "General",
  }).catch(function () {});

  const opts = function (id) { return { adId: id, isTesting: !!cfg.testing, npa: !!cfg.childDirected }; };

  const KINDS = {
    interstitial: {
      id: cfg.interstitial,
      prepare: function (o) { return AdMob.prepareInterstitial(o); },
      show: function () { return AdMob.showInterstitial(); },
      showed: "interstitialAdShowed",
      failed: "interstitialAdFailedToShow",
      closed: "interstitialAdDismissed",
      reward: null,
    },
    rewarded: {
      id: cfg.rewarded,
      prepare: function (o) { return AdMob.prepareRewardVideoAd(o); },
      show: function () { return AdMob.showRewardVideoAd(); },
      showed: "onRewardedVideoAdShowed",
      failed: "onRewardedVideoAdFailedToShow",
      closed: "onRewardedVideoAdDismissed",
      reward: "onRewardedVideoAdReward",
    },
  };
  const isReady = { interstitial: false, rewarded: false };
  const loading = { interstitial: false, rewarded: false };
  let busy = false; // only one ad at a time

  function load(kind) {
    if (loading[kind] || isReady[kind]) return;
    const k = KINDS[kind];
    loading[kind] = true;
    ready.then(function () { return k.prepare(opts(k.id)); })
      .then(function () { isReady[kind] = true; })
      .catch(function () { isReady[kind] = false; })
      .finally(function () { loading[kind] = false; });
  }
  // Resolves true once an ad is ready, or false if none loads within the time limit.
  function whenReady(kind, ms) {
    return new Promise(function (resolve) {
      if (isReady[kind]) return resolve(true);
      load(kind);
      let expired = false;
      const limit = setTimeout(function () { expired = true; }, ms);
      (function check() {
        if (isReady[kind]) { clearTimeout(limit); return resolve(true); }
        if (expired) return resolve(false);
        if (!loading[kind]) load(kind); // a failed load gets one more try while we wait
        setTimeout(check, 250);
      })();
    });
  }
  load("interstitial");
  load("rewarded");

  // Shows one ad. Resolves exactly once with { shown, earned }.
  function show(kind) {
    if (busy) return Promise.resolve({ shown: false, earned: false });
    return whenReady(kind, START_LIMIT).then(function (ok) {
      if (!ok || busy) return { shown: false, earned: false };
      return present(kind);
    });
  }
  function present(kind) {
    return new Promise(function (resolve) {
      busy = true;
      isReady[kind] = false;
      const k = KINDS[kind];
      let shown = false, earned = false, done = false;
      const handles = [];
      let startTimer = null, closeTimer = null;

      function finish() {
        if (done) return;
        done = true;
        busy = false;
        clearTimeout(startTimer);
        clearTimeout(closeTimer);
        handles.forEach(function (h) { Promise.resolve(h).then(function (x) { if (x && x.remove) x.remove(); }).catch(function () {}); });
        isReady[kind] = false;
        setTimeout(function () { load(kind); }, 1000);
        resolve({ shown: shown, earned: earned });
      }
      function listen(name, fn) { if (name) handles.push(AdMob.addListener(name, fn)); }

      listen(k.showed, function () {
        shown = true;
        clearTimeout(startTimer);
        closeTimer = setTimeout(finish, CLOSE_LIMIT);
      });
      listen(k.reward, function () { earned = true; });
      listen(k.failed, finish);
      listen(k.closed, finish);
      startTimer = setTimeout(function () { if (!shown) finish(); }, START_LIMIT);

      try {
        Promise.resolve(k.show()).then(function () {
          if (kind === "rewarded") earned = true; // the plugin resolves showRewardVideoAd when the reward is earned
        }).catch(function () { if (!shown) finish(); });
      } catch (e) {
        finish();
      }
    });
  }

  window.ddAds = {
    // Resolves when the break is over (ad closed, or no ad could be shown).
    interstitial: function () { return show("interstitial").then(function () { return true; }); },
    // Resolves "earned" (watched it: give the continue), "closed" (closed it early) or
    // "failed" (no ad could be shown). Only "earned" gives the reward.
    rewarded: function () {
      return show("rewarded").then(function (r) { return r.earned ? "earned" : (r.shown ? "closed" : "failed"); });
    },
  };
})();
