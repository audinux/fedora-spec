# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Slow_Drift.webp

Name: fm1-Slow_Drift
Version: 1.0.3
Release: 1%{?dist}
Summary: It started without you. Drones, slow chords, panpipe and soft beats, in 41,958 made-up worlds. Light: dark worn tape to bright and clean; the scale shifts too. Complexity: one thing at a time to everyone plays. Beat: none to up front. Evolution: stays put to never the same. FX: it all comes back.
License: MPL-2.0
URL: https://github.com/ctro/slow-drift
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/slowdrift-1.0.3.fwsc

%description
It started without you. Drones, slow chords, panpipe and soft beats, in 41,958 made-up worlds. Light: dark worn tape to bright and clean; the scale shifts too. Complexity: one thing at a time to everyone plays. Beat: none to up front. Evolution: stays put to never the same. FX: it all comes back.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.3-1
- update to Wed Dec 30 2026-1