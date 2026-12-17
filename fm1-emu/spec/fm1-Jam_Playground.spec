# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Jam_Playground
Version: 1.2.0
Release: 1%{?dist}
Summary: Jam Playground plays a new song the moment you turn the FM-1 on. Four synths and eleven drums sound together. Turn a knob to change the vibe, the scale, a sound, or an effect, and play along.
License: GPL-3.0
URL: https://github.com/BunnyOrchard/jam-playground
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/jam-1.2.0.fwsc

%description
Jam Playground plays a new song the moment you turn the FM-1 on. Four synths and eleven drums sound together. Turn a knob to change the vibe, the scale, a sound, or an effect, and play along.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.2.0-1
- update to Thu Dec 17 2026-1