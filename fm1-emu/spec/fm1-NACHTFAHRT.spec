# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-NACHTFAHRT
Version: 1.0.2
Release: 1%{?dist}
Summary: Generative 1970s Berlin School: two sequencers drift against each other over a drone, in eight endless pieces. Play a melody on the white keys and the lead answers it, takes it as its theme and grows new ideas from it.
License: GPL-3.0
URL: https://github.com/FartyPants/fm1-nachtfahrt
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nachtfahrt-1.0.2.fwsc

%description
Generative 1970s Berlin School: two sequencers drift against each other over a drone, in eight endless pieces. Play a melody on the white keys and the lead answers it, takes it as its theme and grows new ideas from it.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Thu Dec 17 2026-1