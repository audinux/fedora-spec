# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Hivegrind_FM1.webp

Name: fm1-Hivegrind_FM1
Version: 0.27.1
Release: 1%{?dist}
Summary: A drone machine: eight drones of six oscillators, 48 in all. Tap a key and it stays. Put a chord in all eight, glide between scenes, and let the shimmer reverb bloom. Strikes, progressions, scales, a runner and punch-in effects. Large print, seven color schemes, and live control from a web page.
License: MPL-2.0
URL: https://github.com/BestChickCorea/hivegrind-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/hivegrindfm1-0.27.1.fwsc

%description
A drone machine: eight drones of six oscillators, 48 in all. Tap a key and it stays. Put a chord in all eight, glide between scenes, and let the shimmer reverb bloom. Strikes, progressions, scales, a runner and punch-in effects. Large print, seven color schemes, and live control from a web page.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.27.1-1
- update to Wed Dec 30 2026-1