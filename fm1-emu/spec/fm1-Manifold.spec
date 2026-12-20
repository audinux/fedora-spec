# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-Manifold.webp

Name: fm1-Manifold
Version: 1.4.0
Release: 1%{?dist}
Summary: Generative just-intonation firmware for the FM-1. Two layers of moving points wander a map of 56 scales and play the notes they pass. Its voices are additive: every note is built from exact whole-number harmonics and undertones, so chords fuse instead of beating, and the drums are struck from the…
License: MPL-2.0
URL: https://github.com/stets43/Manifold
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/manifold-1.4.0.fwsc

%description
Generative just-intonation firmware for the FM-1. Two layers of moving points wander a map of 56 scales and play the notes they pass. Its voices are additive: every note is built from exact whole-number harmonics and undertones, so chords fuse instead of beating, and the drums are struck from the…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.0-1
- update to Sun Dec 20 2026-1