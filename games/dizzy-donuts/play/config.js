// Dizzy Donuts settings.

// AdMob ad units (Dizzy Donuts' own).
//    Leave testing as true. The ad plugin then swaps in Google's sample ads, so TestFlight builds are
//    safe to tap. `npm run appstore` switches the App Store build to real ads by itself.
//    Never tap your own real ads.
window.DD_ADS = {
  testing: true,
  interstitial: "ca-app-pub-4466074981037210/8898016388",
  rewarded: "ca-app-pub-4466074981037210/4599678726",
  // Most players are children, so ask Google for child-safe (G-rated, non-personalised) ads only.
  childDirected: true
};
