# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Makohai.webp

Name: fm1-Makohai
Version: 1.6.2
Release: 1%{?dist}
Summary: A generative groovebox in the style of early-90s PC tracker music. Six lanes (lead, arp, pad, bass, drums and sfx) play parts composed live in eighteen styles. You don't program steps, you mix styles: blend the next one in lane by lane, shape each lane with tracker effects and call the drop.
License: GPL-3.0
URL: https://github.com/delirioux/makohai
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/makohai-1.6.2.fwsc

%description
A generative groovebox in the style of early-90s PC tracker music. Six lanes (lead, arp, pad, bass, drums and sfx) play parts composed live in eighteen styles. You don't program steps, you mix styles: blend the next one in lane by lane, shape each lane with tracker effects and call the drop.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.6.2-1
- update to Sat Jan 02 2027-1