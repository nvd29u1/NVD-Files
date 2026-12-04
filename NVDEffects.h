// NVDEffects.h — NVD Files 3.0.0 build 2.
//
// C entry points into Effects/NVDEffects.swift (Siri Wave background +
// BorderBeam border for the scan screens' loading elements). Implemented
// with @_cdecl so the ObjC scan screens need no generated Swift header.
#import <UIKit/UIKit.h>

/// Siri Wave only, as a plain background view for a loading element
/// (Wave mode, no glass card, no button). Nil when Metal or the shader
/// library is unavailable (then the element keeps its plain UI).
UIView *_Nullable nvd_siri_wave_view(void);

/// BorderBeam border only: a clear view whose only visible part is the
/// animated beam along its outline. `radius` is the corner radius of
/// the card this view borders. Nil when Metal or the shader library is
/// unavailable.
UIView *_Nullable nvd_beam_border_view(double radius);
