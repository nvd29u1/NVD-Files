// NVDEffects.swift — NVD Files 3.0.0 build 1.
//
// Siri animation strip for the scan screens: a glass card (vendored
// LiquidGlassKit) holding the Siri Metal animation, with a plum BorderBeam
// whose shape always matches the view it outlines. Build 14 put the strip
// under the Prism home hero; 3.0.0 build 1 moved it to the scan screens
// (Cache Cleaner + Apps table headers via wq_scan_header(), and the
// full-scan window) — the home screen has no strip anymore.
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
// (see .github/workflows/appintents-metadata.yml); the strip is skipped
// at runtime when Metal or the shader functions are unavailable, so the
// home screen stays intact on any device. Drawing only: no network,
// no permissions, no data access.

import Metal
import MetalKit
import SwiftUI
import UIKit

/// The Siri strip as a plain UIView, so the ObjC scan screens can add it
/// to their headers and stacks. The UIHostingController is retained here;
/// its view fills the strip. Called from WQUI.m (wq_scan_header) and
/// main.m (WQScanWindowController) through nvd_siri_strip_view().
@objc final class NVDSiriStripView: UIView {
    private var hosting: UIHostingController<NVDSiriStripContent>?

    /// True only when the device can run the shaders. Checked before the
    /// view is built, so SiriRenderer's fatalError paths are never hit.
    static var canRender: Bool {
        guard let device = MTLCreateSystemDefaultDevice() else { return false }
        guard let library = try? device.makeDefaultLibrary(bundle: .main) else { return false }
        return library.makeFunction(name: "siriWaveFragment") != nil
            && library.makeFunction(name: "siriFluidDotsFragment") != nil
            && library.makeFunction(name: "borderBeam") != nil
    }

    override init(frame: CGRect) {
        super.init(frame: frame)
        backgroundColor = .clear
        let hosting = UIHostingController(rootView: NVDSiriStripContent())
        hosting.view.backgroundColor = .clear
        hosting.view.translatesAutoresizingMaskIntoConstraints = false
        addSubview(hosting.view)
        NSLayoutConstraint.activate([
            hosting.view.topAnchor.constraint(equalTo: topAnchor),
            hosting.view.bottomAnchor.constraint(equalTo: bottomAnchor),
            hosting.view.leadingAnchor.constraint(equalTo: leadingAnchor),
            hosting.view.trailingAnchor.constraint(equalTo: trailingAnchor),
            heightAnchor.constraint(equalToConstant: 72),
        ])
        self.hosting = hosting
    }

    required init?(coder: NSCoder) {
        fatalError("init(coder:) has not been implemented")
    }
}

/// C entry point for the ObjC home screen (see NVDEffects.h).
@_cdecl("nvd_siri_strip_view")
public func nvd_siri_strip_view() -> UIView? {
    guard NVDSiriStripView.canRender else { return nil }
    return NVDSiriStripView(frame: .zero)
}

private struct NVDSiriStripContent: View {
    @State private var mode: SiriAnimationMode = .wave

    private static let plum = Color(red: 121 / 255, green: 26 / 255, blue: 60 / 255)

    var body: some View {
        ZStack(alignment: .bottomTrailing) {
            // Glass card behind the animation; the 6pt rim shows around it.
            RoundedRectangle(cornerRadius: 22, style: .continuous)
                .fill(.clear)
                .glassSurface(.tinted(Self.plum), in: .roundedRectangle(cornerRadius: 22))
            SiriMetalView(mode: mode)
                .clipShape(RoundedRectangle(cornerRadius: 16, style: .continuous))
                .padding(6)
            // Round mode button: a real circle, so its beam is .circle —
            // never a square beam on a round button.
            Button(action: { mode = mode == .wave ? .fluidDots : .wave }) {
                Image(systemName: mode == .wave ? "waveform" : "circle.dotted")
                    .font(.system(size: 17, weight: .semibold))
                    .foregroundStyle(.white)
                    .frame(width: 40, height: 40)
                    .glassSurface(.tinted(Self.plum), in: .circle)
                    .nvdBorderBeam(shape: .circle)
            }
            .buttonStyle(.plain)
            .padding(12)
            .accessibilityLabel(mode == .wave
                ? "Chuyển sang hiệu ứng Fluid Dots"
                : "Chuyển sang hiệu ứng Wave")
        }
        // The card's beam follows its real outline: rounded 22, the same
        // radius as the glass card above.
        .nvdBorderBeam(shape: .rounded(22))
    }
}
