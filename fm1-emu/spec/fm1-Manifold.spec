# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Manifold.webp

Name: fm1-Manifold
Version: 1.4.0
Release: 1%{?dist}
Summary: Generative just-intonation firmware for the FM-1. Moving points wander 56 scales and play the notes they pass through additive voices of exact harmonics, so chords fuse. Drums struck from the same partials, a rhythm without a grid, four knobs, and Recall to continue your playing.
License: MPL-2.0
URL: https://github.com/stets43/Manifold
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/manifold-1.4.0.fwsc

%description
Generative just-intonation firmware for the FM-1. Moving points wander 56 scales and play the notes they pass through additive voices of exact harmonics, so chords fuse. Drums struck from the same partials, a rhythm without a grid, four knobs, and Recall to continue your playing.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to Wed Dec 30 2026-1