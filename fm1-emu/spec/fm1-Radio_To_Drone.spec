# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Radio_To_Drone.webp

Name: fm1-Radio_To_Drone
Version: 1.5.0
Release: 1%{?dist}
Summary: Radio To Drone turns the M-VAVE FM-1 into a Wi-Fi soundscape machine. Explore over 500 radio stations, 100 field recordings and live microphones around the world. Sample them, or your computer over USB, then layer loops, grains and slow drones across three tracks while the live stream plays on.
License: MPL-2.0
URL: https://github.com/MatiasBrunacci/radio-to-drone
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/radiotodrone-1.5.0.fwsc

%description
Radio To Drone turns the M-VAVE FM-1 into a Wi-Fi soundscape machine. Explore over 500 radio stations, 100 field recordings and live microphones around the world. Sample them, or your computer over USB, then layer loops, grains and slow drones across three tracks while the live stream plays on.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.5.0-1
- update to Thu Dec 31 2026-1