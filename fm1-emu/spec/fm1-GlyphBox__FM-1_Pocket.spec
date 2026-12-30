# Status: active
# Tag: Firmware, Tracker
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GlyphBox__FM-1_Pocket.webp

Name: fm1-GlyphBox__FM-1_Pocket
Version: 0.3
Release: 1%{?dist}
Summary: An eight-track music tracker for the FM-1. Build songs from reusable 16-step phrases, shape pulse, wave and noise instruments, and use tracker commands, filter, drive and delay. Save up to four songs on the device.
License: MIT
URL: https://github.com/NoxBright/GlyphBox-FM-1-Pocket
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/glyphboxfm1pocket-0.3.fwsc

%description
An eight-track music tracker for the FM-1. Build songs from reusable 16-step phrases, shape pulse, wave and noise instruments, and use tracker commands, filter, drive and delay. Save up to four songs on the device.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Wed Dec 30 2026-1