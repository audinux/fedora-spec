# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-L_RRY.webp

Name: fm1-L_RRY
Version: 1.0
Release: 1%{?dist}
Summary: Five sound sources, two filters, two dirt stages, and MORPH to glide between two versions of every patch. And you can pan every part of the sound. Best with headphones.
License: GPL-3.0
URL: https://github.com/oscillr/LRRY
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lrry-1.0.fwsc

%description
Five sound sources, two filters, two dirt stages, and MORPH to glide between two versions of every patch. And you can pan every part of the sound. Best with headphones.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Thu Dec 31 2026-1