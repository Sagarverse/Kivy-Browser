from kivy.app import App
from kivy.utils import platform
from kivy.core.window import Window
from kivy.event import EventDispatcher
from core.browser_controller import BrowserController

if platform == 'android':
    from android.permissions import request_permissions, Permission, check_permission
    from jnius import autoclass
    PermissionRequest = autoclass('android.webkit.PermissionRequest')

class BrowserApp(App, EventDispatcher):
    
    __events__ = ('on_activity_result',)

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        if platform == 'android':
            from android import mActivity
            self.activity = mActivity
            # Bind to the activity's onActivityResult
            self.activity.bind(onActivityResult=lambda rc, res, data: self.dispatch('on_activity_result', rc, res, data))
        
        self.permission_callbacks = {}

    def on_activity_result(self, requestCode, resultCode, intent):
        # This event will be caught by the active WebView adapter
        pass

    def build(self):
        # Same as Step 2...
        return BrowserController()

    def on_start(self):
        if platform == 'android':
            # Simplified initial permission request. Specific permissions will be requested on-demand.
            request_permissions([Permission.INTERNET, Permission.WRITE_EXTERNAL_STORAGE])

    def request_android_permissions(self, resources, callback):
        """
        Translates WebView resource requests into Android permissions and requests them.
        """
        perms_to_request = []
        # Translate WebView constants to Android Manifest permissions
        if PermissionRequest.RESOURCE_VIDEO_CAPTURE in resources:
            perms_to_request.append(Permission.CAMERA)
        if PermissionRequest.RESOURCE_AUDIO_CAPTURE in resources:
            perms_to_request.append(Permission.RECORD_AUDIO)
        
        if not perms_to_request:
            callback(True, True) # Nothing to request, grant immediately
            return
            
        # Store callback and request
        # A simple approach for a single outstanding request
        self.permission_callbacks['webview'] = callback
        request_permissions(perms_to_request, self.on_request_permissions_result)

    def on_request_permissions_result(self, permissions, grants):
        """
        Global handler for all permission request results.
        """
        Logger.info(f"KivyBrowser: on_request_permissions_result: {permissions}, {grants}")
        # Find the appropriate callback and fire it
        if 'webview' in self.permission_callbacks:
            self.permission_callbacks['webview'](permissions, grants)
            del self.permission_callbacks['webview']