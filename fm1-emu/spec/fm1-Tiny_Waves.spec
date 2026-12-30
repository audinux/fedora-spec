# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Tiny_Waves.webp

Name: fm1-Tiny_Waves
Version: 1.1.0
Release: 1%{?dist}
Summary: Fly one of six birds down rolling waves and play the keyboard as you go. Each bird has its own call and wingbeat. The music follows your speed, height and landings across seven scenes. Race for 60 seconds or stay in free flight.
License: AGPL-3.0
URL: https://github.com/du-song/fm1-tinywaves
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/tinywaves-1.1.0.fwsc

%description
Fly one of six birds down rolling waves and play the keyboard as you go. Each bird has its own call and wingbeat. The music follows your speed, height and landings across seven scenes. Race for 60 seconds or stay in free flight.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Wed Dec 30 2026-1