# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ORBITA.webp

Name: fm1-ORBITA
Version: 2.0.17
Release: 1%{?dist}
Summary: Three FM voices create interlocking rhythms while the screen draws their orbits in real time. Press PLAY, shape the patterns with density and phase, switch scenes, or play along on the keys. Each voice has 33 sounds.
License: GPL-3.0
URL: https://github.com/drophlex/ORBITA
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/orbita-2.0.14.fwsc

%description
Three FM voices create interlocking rhythms while the screen draws their orbits in real time. Press PLAY, shape the patterns with density and phase, switch scenes, or play along on the keys. Each voice has 33 sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 2.0.17-1
- update to Wed Dec 30 2026-1