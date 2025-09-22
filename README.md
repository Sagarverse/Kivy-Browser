# KivyBrowser - Step 2: Tabs and Core Features

This step adds significant functionality to the browser, including a multi-tab interface, a bottom navigation bar, and the backend services for bookmarks and history.

## New Features

* **Tabbed Browsing:** Create, switch, and manage multiple tabs.
* **Bottom Navigation:** Easy access to Back, Forward, and Reload controls.
* **Bookmarks & History:** The services for storing bookmarks and history are implemented using simple JSON files. The UI for managing them is still pending.
* **Improved Android Integration:** The Android WebView is now correctly embedded *within* the Kivy layout, allowing Kivy UI elements (like toolbars) to coexist on the screen.

## How to Build and Run

The process is the same as in Step 1. Ensure the new files (`bookmarks.json`, `history.json`) are created or can be created by the app.

```bash
buildozer android debug deploy run
# KivyBrowser - Step 3: Native Camera and File Access

This step implements deep native integration on Android, allowing web pages to interact with the device's camera and file system through standard web APIs.

## New Features

* **File Uploads:** Web pages using `<input type="file">` now trigger the native Android file chooser, allowing users to select files from their device or gallery.
* **Camera Access (`getUserMedia`):** Web pages requesting camera access via `navigator.mediaDevices.getUserMedia` will now trigger a native Android runtime permission prompt. If granted, the web page will receive the camera stream.

## How to Test

1.  Build and deploy the app to your Android device (`buildozer android debug deploy run`).
2.  Host the test files (`tests/test_upload.html` and `tests/test_camera.html`) on a local server or a public service like GitHub Pages.
3.  **To Test File Upload:**
    * Navigate to your `test_upload.html` page in the browser.
    * Click the "Choose File" button.
    * The native Android file chooser should appear.
    * Select an image. The image should appear as a preview on the web page.
4.  **To Test Camera Access:**
    * Navigate to your `test_camera.html` page.
    * Click the "Start Camera" button.
    * The app should show the standard Android permission prompt for camera access.
    * If you "Allow" the permission, the live camera feed should appear inside the `<video>` element on the web page.