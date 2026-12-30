# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Son_of_Perk.webp

Name: fm1-Son_of_Perk
Version: 1.0
Release: 1%{?dist}
Summary: Original 4-voice drum synth inspired by the workflow of the Erica Synths Perkons HD-01. Not affiliated with or endorsed by Erica Synths.
License: GPL-3.0
URL: https://github.com/ShadyBaklawa/son-of-perk
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sonofperk-1.0.fwsc

%description
Original 4-voice drum synth inspired by the workflow of the Erica Synths Perkons HD-01. Not affiliated with or endorsed by Erica Synths.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1