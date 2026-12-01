////////////////////////////////////////////////////
// COHI-Player-Universal
// C-QUAM (Motorola AM-Stereo) modulator core, shared by
//   cohi_stemlab_live_upconverter.cpp (complex I/Q)
//   cohi_native_upconverter.cpp       (real RF: FL2K / smiSDR raw)
//
// C-QUAM signal (complex envelope, per station):
//   A = 1 + (L+R)                    envelope, mono compatible
//   B = (L-R) + pilot                quadrature part, pilot = 25 Hz, 5 %
//   z = A * (A + jB) / sqrt(A^2+B^2)
// => |z| = A (an envelope detector sees plain AM L+R),
//    arg(z) = atan(B/A) (phase modulation carries L-R).
//
// Input per station: stereo, 2 x 8 bit PCM (unsigned, interleaved L,R),
// 88.2 kHz, audio band-limited to <= 10 kHz (done by the ffmpeg decoder).
// L,R are brought to the output sample rate with a 4-point Catmull-Rom
// interpolator BEFORE the non-linear step, so that the images of the
// audio sample rate do not fall into neighbouring channels.
////////////////////////////////////////////////////
#pragma once

#include <cmath>
#include <cstdint>

namespace cquam {

constexpr double AUDIO_RATE_HZ   = 88200.0;   // informative; the rate comes from --live-channel
constexpr double PILOT_HZ        = 25.0;   // C-QUAM stereo pilot
constexpr float  PILOT_LEVEL     = 0.05f;  // 5 % modulation of the carrier
constexpr float  MIN_ENVELOPE    = 0.02f;  // never let 1+L+R reach 0

// One 25 Hz oscillator shared by all C-QUAM stations (rotation, double precision).
struct PilotOscillator {
    double c = 1.0, s = 0.0, dc = 1.0, ds = 0.0;
    void init(double output_rate_hz) {
        const double a = 2.0 * M_PI * PILOT_HZ / output_rate_hz;
        dc = std::cos(a);
        ds = std::sin(a);
    }
    inline float next() {
        const double nc = c * dc - s * ds;
        const double ns = s * dc + c * ds;
        c = nc;
        s = ns;
        return static_cast<float>(s);
    }
    void renormalize() {
        const double k = 1.5 - 0.5 * (c * c + s * s);
        c *= k;
        s *= k;
    }
};

struct Stage {
    float l[4] = {0.f, 0.f, 0.f, 0.f};
    float r[4] = {0.f, 0.f, 0.f, 0.f};

    inline void push(float lv, float rv) {
        l[0] = l[1]; l[1] = l[2]; l[2] = l[3]; l[3] = lv;
        r[0] = r[1]; r[1] = r[2]; r[2] = r[3]; r[3] = rv;
    }
    inline void hold() { push(l[3], r[3]); }       // decoder starved: repeat last sample

    static inline float catmull_rom(const float* p, float t) {
        const float a = -0.5f * p[0] + 1.5f * p[1] - 1.5f * p[2] + 0.5f * p[3];
        const float b =         p[0] - 2.5f * p[1] + 2.0f * p[2] - 0.5f * p[3];
        const float c = -0.5f * p[0] + 0.5f * p[2];
        return ((a * t + b) * t + c) * t + p[1];
    }

    // t: position between the two middle samples (0..1)
    // depth_gain: modulation depth * AGC gain; l/r in +-1.0 (full scale)
    // pilot: shared 25 Hz oscillator value (-1..1)
    // Result: complex envelope z (carrier amplitude 1.0 = unmodulated).
    inline void modulate(float t, float depth_gain, float pilot,
                         float& zr, float& zi) const {
        const float lv = catmull_rom(l, t);
        const float rv = catmull_rom(r, t);
        float m = 0.5f * depth_gain * (lv + rv);
        if (m < MIN_ENVELOPE - 1.0f) m = MIN_ENVELOPE - 1.0f;
        const float A = 1.0f + m;
        const float B = 0.5f * depth_gain * (lv - rv) + PILOT_LEVEL * pilot;
        const float inv = 1.0f / std::sqrt(A * A + B * B);
        zr = A * A * inv;
        zi = A * B * inv;
    }
};

}  // namespace cquam
