# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-TA1WAN.webp

Name: fm1-TA1WAN
Version: 1.1.7
Release: 1%{?dist}
Summary: TA1WAN (Taiwan): sixteen places in Taiwan, each a full-screen animated picture you play, from Jiufen lanterns and Alishan sunrise to the Mazu procession and the garbage-truck tune. Built on h1 by Jake Handy: same controls, loop recorder and sequencer, new art and sounds.
License: MIT
URL: https://github.com/RealTalkCompany/ta1wan
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ta1wan-1.1.7.fwsc

%description
TA1WAN (Taiwan): sixteen places in Taiwan, each a full-screen animated picture you play, from Jiufen lanterns and Alishan sunrise to the Mazu procession and the garbage-truck tune. Built on h1 by Jake Handy: same controls, loop recorder and sequencer, new art and sounds.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.7-1
- update to Wed Dec 30 2026-1