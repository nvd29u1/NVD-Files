// NVDEffects.h — NVD Files 3.0.0 build 1.
//
// C entry point into Effects/NVDEffects.swift (the Siri animation strip
// for the scan screens). Implemented with @_cdecl so the ObjC scan screens
// need no generated Swift header.
#import <UIKit/UIKit.h>

/// The Siri strip view, or nil when Metal or the shader library is
/// unavailable (then the scan screens simply show no strip).
UIView *_Nullable nvd_siri_strip_view(void);
