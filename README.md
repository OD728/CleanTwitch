# CleanTwitch: Twitch Clutter Removal CSS

**Twitch CSS:** CleanTwitch is a CSS stylesheet designed to remove distracting UI elements from Twitch.tv for a focused viewing experience. It is optimized for use with FrankerFaceZ (FFZ).

## Features

* **Monetization and Promos**: Removes "Get Bits," "Gift Turbo," "Go Ad-Free," Hype Train, and promotional banners (Bonus Round, Legendary Emotes, SUBtember, gift sub discounts).
* **Navigation**: Hides Stories, "Upcoming Streams," and unnecessary sidebar headers.
* **Stream Info**: Removes subscriber goals, share buttons, and user card whisper buttons.
* **Chat**: Hides new item indicators for bits and gifts.
* **Visual Improvements**: Applies transparency to the "About" panel and unifies FFZ metadata styling.
* **Check the toggle options**

## Installation

1. Install a CSS manager extension such as [Stylus](https://github.com/openstyles/stylus).
2. Copy the content of `twitch_clutter_removal.css` or use [Usersyles](https://userstyles.world/style/22655)
3. Create a new style in Stylus, paste the code, and set the domain to `twitch.tv`.

## Browser Extension

The `extension/` folder is the same CSS as an extension for Chrome (120+) and Firefox (142+), so Stylus isn't needed. The toggle options are in its toolbar popup. It collects no data. Use either the extension or the Stylus style, not both.

* **Chrome**: Open `chrome://extensions`, turn on Developer mode, click "Load unpacked" and pick the `extension/` folder.
* **Firefox**: Open `about:debugging#/runtime/this-firefox`, click "Load Temporary Add-on" and pick `extension/manifest.json`. It is removed when Firefox restarts; a permanent install needs a version signed by Mozilla.

After changing `twitch_clutter_removal.css`, run `python3 tools/build_extension.py` to update the extension and create the zip in `dist/`.

## Recommended Configuration

For proper metadata styling, the following FrankerFaceZ settings are required under Channel > Metadata:
* Enable Player Statistics.
* Enable Hide Twitch's Native Stream Uptime.

## Theming and Utilities

* **[Catppuccin for Twitch](https://github.com/catppuccin/userstyles/tree/main/styles/twitch)**: A beautiful, soothing pastel theme that complements the clutter removal.
* **[Twitch Title Shortener](https://github.com/OD728/STwitchT)**: A userscript to keep long stream titles concise.

## Recent Updates

### Version 3.34
* **Promos**: Hides the blue "Bonus Round / Gift Sub Level" banner over chat; drops the old Bonus Round selectors it replaces.

### Version 3.33
* **Promos**: Combines the promo banner rules and hides the Bonus Round chat bar.
* **Sidebar**: Nudges the collapsed sidebar heading icons 4px to the right.

### Version 3.32
* **Promos**: Hides the Bonus Round banner.

### Version 3.31
* **Promos**: Hides the Legendary Emotes banner.

### Version 3.30
* **Hype Train**: Hides the Shared Hype Train.
* **Promos**: Removes the GTA VI banner rules.

### Version 3.29
* **Promos**: Hides the GTA VI launch bottom banner ("GTAVI is LIVE") and other event bottom banners.

### Version 3.28
* **Directory Cleanup**: Hides the new "Recent Recaps" carousel on category pages.
