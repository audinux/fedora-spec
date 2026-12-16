# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-ALEMAJER33
Version: 0.6.2
Release: 1%{?dist}
Summary: Explore six generative worlds, from spacious ambient to hypnotic beats. Shape bass, drums and pads, bend tape echoes and bring in synthesized water and wildlife. Portal moves between worlds while the tempo stays steady. Interface in Brazilian Portuguese.
License: GPL-3.0
URL: https://github.com/alemajer/ALEMAJER33
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/alemajer33-0.6.2.fwsc

%description
Explore six generative worlds, from spacious ambient to hypnotic beats. Shape bass, drums and pads, bend tape echoes and bring in synthesized water and wildlife. Portal moves between worlds while the tempo stays steady. Interface in Brazilian Portuguese.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 16 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.2-1
- update to Wed Dec 16 2026-1