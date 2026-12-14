# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Radio_To_Drone
Version: 1.0.0
Release: 1%{?dist}
Summary: Stream live radio and field recordings from around the world over Wi-Fi, directly on the M-VAVE FM-1. Sample them across three tracks, shape them with Clip, Grain and Stretch, and build evolving soundscapes with Euclidean patterns, Orbit and effects.
License: MPL-2.0
URL: https://github.com/MatiasBrunacci/radio-to-drone
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/radiotodrone-1.0.0.fwsc

%description
Stream live radio and field recordings from around the world over Wi-Fi, directly on the M-VAVE FM-1. Sample them across three tracks, shape them with Clip, Grain and Stretch, and build evolving soundscapes with Euclidean patterns, Orbit and effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Mon Dec 14 2026-1