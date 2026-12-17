# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-ARP_WAV_09
Version: 1.0.9
Release: 1%{?dist}
Summary: Minimalist, instinctive FirmWare: no menu, no sound presets, everything is played with the knobs. Six voices to play alone or chain together: ARP, WAV drone, SEQ, KIT drums, X02 ghost and alien noises, A09 ghost radio.
License: GPL-3.0
URL: https://github.com/wav0902/wav-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/arpwav09-1.0.9.fwsc

%description
Minimalist, instinctive FirmWare: no menu, no sound presets, everything is played with the knobs. Six voices to play alone or chain together: ARP, WAV drone, SEQ, KIT drums, X02 ghost and alien noises, A09 ghost radio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.9-1
- update to Thu Dec 17 2026-1