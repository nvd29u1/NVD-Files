// NVDEffects.h — NVD Files 2.1 build 14.
//
// C entry point into Effects/NVDEffects.swift (the Siri animation strip
// for the Prism home screen). Implemented with @_cdecl so the ObjC home
// screen needs no generated Swift header.
#import <UIKit/UIKit.h>

/// The Siri strip view, or nil when Metal or the shader library is
/// unavailable (then the home screen simply shows no strip).
UIView *_Nullable nvd_siri_strip_view(void);
