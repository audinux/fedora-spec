# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Castletunia.webp

Name: fm1-Castletunia
Version: 1.4.2
Release: 1%{?dist}
Summary: 16-bit JRPG boss fights as a musical instrument. Play a riff on the keyboard and your three-hero party—Fighter, Cleric, and Sorceress—weaves it into a live fantasy battle soundtrack across nine pixel-art realms, while bosses wind up drum-roll counter-attacks that curse your beat, harmony, and…
License: GPL-3.0
URL: https://github.com/provostprovost/castletunia
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/castletunia-1.4.2.fwsc

%description
16-bit JRPG boss fights as a musical instrument. Play a riff on the keyboard and your three-hero party—Fighter, Cleric, and Sorceress—weaves it into a live fantasy battle soundtrack across nine pixel-art realms, while bosses wind up drum-roll counter-attacks that curse your beat, harmony, and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.4.2-1
- update to Wed Dec 30 2026-1