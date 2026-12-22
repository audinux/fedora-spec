# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# fm1-FROST-1.webp

Name: fm1-FROST-1
Version: 0.9.2
Release: 1.beta%{?dist}
Summary: Autoplay black metal generator. Riffs, drums, bass and atmosphere play by themselves, song after song, in seven styles from raw to dungeon synth. Steer style, intensity, tempo and lo-fi, hold keys for tremolo riffs and play 19 performance effects.
License: MPL-2.0
URL: https://github.com/DoctorHobel/frost-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/frost1-0.9.2-beta.fwsc

%description
Autoplay black metal generator. Riffs, drums, bass and atmosphere play by themselves, song after song, in seven styles from raw to dungeon synth. Steer style, intensity, tempo and lo-fi, hold keys for tremolo riffs and play 19 performance effects.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Tue Dec 22 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.2-1.beta
- update to Tue Dec 22 2026-1