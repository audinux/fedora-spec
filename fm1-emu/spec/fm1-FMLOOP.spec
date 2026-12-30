# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMLOOP.webp

Name: fm1-FMLOOP
Version: 2.2.1
Release: 1%{?dist}
Summary: A chip band in a loop pedal for the FM-1. Press PLAY and the band starts: play the lead over it, press REC and it loops. Drums, bass, chords and lead are pixel creatures, the lit keys fit the chord, the band improvises on your loops, sections A B C have fills, 16 punch-in FX.
License: MIT
URL: https://github.com/ewlusky/fmloop-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmloop-2.2.1.fwsc

%description
A chip band in a loop pedal for the FM-1. Press PLAY and the band starts: play the lead over it, press REC and it loops. Drums, bass, chords and lead are pixel creatures, the lit keys fit the chord, the band improvises on your loops, sections A B C have fills, 16 punch-in FX.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.2.1-1
- update to Wed Dec 30 2026-1