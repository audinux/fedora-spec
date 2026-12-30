# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Stillwave.webp

Name: fm1-Stillwave
Version: 1.0.0
Release: 1%{?dist}
Summary: Turn the FM-1 into a pocket lo-fi radio with 14 themed stations, cozy animated pixel-art scenes, automatically generated music, five drum-free presets, playable keys and adjustable mixes.
License: MPL-2.0
URL: https://github.com/Modwavelabs/stillwave
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/stillwave-1.0.0.fwsc

%description
Turn the FM-1 into a pocket lo-fi radio with 14 themed stations, cozy animated pixel-art scenes, automatically generated music, five drum-free presets, playable keys and adjustable mixes.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1