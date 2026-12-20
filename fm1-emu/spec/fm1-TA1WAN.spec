# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-TA1WAN.webp

Name: fm1-TA1WAN
Version: 1.0.0
Release: 1%{?dist}
Summary: TA1WAN (Taiwan): sixteen places in Taiwan, each a full-screen animated picture you play, from Jiufen lanterns and Alishan sunrise to the Mazu procession and the garbage-truck tune. Built on h1 by Jake Handy: same controls, loop recorder and sequencer, new art and sounds.
License: MIT
URL: https://github.com/RealTalkCompany/ta1wan
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ta1wan-1.0.0.fwsc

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
* Sun Dec 20 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Sun Dec 20 2026-1