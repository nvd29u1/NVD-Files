// NVDEffects.swift — NVD Files 3.0.0 build 2.
//
// Siri Wave as the *background* of a functional loading element, and a
// BorderBeam border around that same element. Build 1 put a decorative
// Siri strip (glass card + mode button) at the top of the scan screens;
// build 2 removes it entirely. Rule: replace, never layer on top — the
// wave replaces a loading element's old background and progress bar, the
// beam is that element's border, nothing decorative is added.
//
// Sources (all vendored into Effects/, licenses kept there):
// - SiriMetalView.swift + SiriShaders.metal: Siri iOS 27 animation, MIT,
//   Copyright 2026 Will Suo (WillSuo-Github/Siri27SiriAnimation).
// - LiquidGlassKit 2.1.0 (Effects/LiquidGlassKit/): MIT, Copyright 2026
//   Muhittin Camdali. iOS 26+ uses SwiftUI glassEffect natively;
//   iOS 17-25 falls back to blur + tint + bright edge, same code.
// - BorderBeam (Effects/BorderBeam*.swift + BorderBeam.metal): MIT,
//   ismnoiet. iOS 17+ only; below 17 the views render plain.
// The .metal files compile on macOS into the app's default.metallib
// (see .github/workflows/appintents-metadata.yml); the views are skipped
// at runtime when Metal or the shader functions are unavailable, so the
// scan screens keep their plain loading UI on any device. Drawing only:
// no network, no permissions, no data access.

import Metal
import MetalKit
import SwiftUI
import UIKit

/// The Siri Wave as a plain UIView background, so the ObjC scan screens
/// can put it *behind* a loading element's labels. Wave only, no glass
/// card, no mode button. The UIHostingController is retained here; its
/// view fills this view. Callers insert it below the labels and remove
/// it when the element stops loading, so the animation never runs idle.
@available(iOS 26.0, *)
@objc final class NVDSiriWaveView: UIView {
    private var hosting: UIHostingController<SiriMetalView>?

    /// True only when the device can run the shaders. Checked before the
    /// view is built, so SiriRenderer's fatalError paths are never hit.
    static var canRender: Bool {
        guard let device = MTLCreateSystemDefaultDevice() else { return false }
        guard let library = try? device.makeDefaultLibrary(bundle: .main) else { return false }
        return library.makeFunction(name: "siriWaveFragment") != nil
            && library.makeFunction(name: "borderBeam") != nil
    }

    override init(frame: CGRect) {
        super.init(frame: frame)
        backgroundColor = .clear
        isUserInteractionEnabled = false
        let hosting = UIHostingController(rootView: SiriMetalView(mode: .wave))
        hosting.view.backgroundColor = .clear
        hosting.view.isUserInteractionEnabled = false
        hosting.view.translatesAutoresizingMaskIntoConstraints = false
        addSubview(hosting.view)
        NSLayoutConstraint.activate([
            hosting.view.topAnchor.constraint(equalTo: topAnchor),
            hosting.view.bottomAnchor.constraint(equalTo: bottomAnchor),
            hosting.view.leadingAnchor.constraint(equalTo: leadingAnchor),
            hosting.view.trailingAnchor.constraint(equalTo: trailingAnchor),
        ])
        self.hosting = hosting
    }

    required init?(coder: NSCoder) {
        fatalError("init(coder:) has not been implemented")
    }
}

/// C entry point for the ObjC scan screens (see NVDEffects.h).
@_cdecl("nvd_siri_wave_view")
public func nvd_siri_wave_view() -> UIView? {
    guard #available(iOS 26.0, *), NVDSiriWaveView.canRender else { return nil }
    return NVDSiriWaveView(frame: .zero)
}

/// BorderBeam border only: a clear view whose only visible part is the
/// animated beam along its outline (no surface, no content). ObjC puts
/// it over a functional card as that card's border — never as a separate
/// decorative card. The beam overlay draws nothing away from the edge,
/// so the card's labels stay fully visible through it.
@available(iOS 26.0, *)
@objc final class NVDBeamBorderView: UIView {
    private var hosting: UIHostingController<AnyView>?

    init(radius: CGFloat) {
        super.init(frame: .zero)
        backgroundColor = .clear
        isUserInteractionEnabled = false
        let content = Color.clear.nvdBorderBeam(shape: .rounded(radius))
        let hosting = UIHostingController(rootView: AnyView(content))
        hosting.view.backgroundColor = .clear
        hosting.view.isUserInteractionEnabled = false
        hosting.view.translatesAutoresizingMaskIntoConstraints = false
        addSubview(hosting.view)
        NSLayoutConstraint.activate([
            hosting.view.topAnchor.constraint(equalTo: topAnchor),
            hosting.view.bottomAnchor.constraint(equalTo: bottomAnchor),
            hosting.view.leadingAnchor.constraint(equalTo: leadingAnchor),
            hosting.view.trailingAnchor.constraint(equalTo: trailingAnchor),
        ])
        self.hosting = hosting
    }

    required init?(coder: NSCoder) {
        fatalError("init(coder:) has not been implemented")
    }
}

/// C entry point for the ObjC scan screens (see NVDEffects.h).
/// `radius` is the corner radius of the card this view borders.
@_cdecl("nvd_beam_border_view")
public func nvd_beam_border_view(_ radius: Double) -> UIView? {
    guard #available(iOS 26.0, *), NVDSiriWaveView.canRender else { return nil }
    return NVDBeamBorderView(radius: CGFloat(radius))
}
