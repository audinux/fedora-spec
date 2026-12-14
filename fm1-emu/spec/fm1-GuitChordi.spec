# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-GuitChordi
Version: 0.1.0-beta.1
Release: 1%{?dist}
Summary: A chord and string instrument: 16 synthesized sounds, 50 chord styles, editable voicings, guitar tunings, and Freeplay, Strum and Arp modes with partial-chord pulses.
License: GPL-3.0
URL: https://github.com/stoogs/guitchordi
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/guitchordi-0.1.0-beta.1.fwsc

%description
A chord and string instrument: 16 synthesized sounds, 50 chord styles, editable voicings, guitar tunings, and Freeplay, Strum and Arp modes with partial-chord pulses.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.0-beta.1-1
- update to Mon Dec 14 2026-1