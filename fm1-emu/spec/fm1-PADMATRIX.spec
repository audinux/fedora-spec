# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PADMATRIX.webp

Name: fm1-PADMATRIX
Version: 1.1.0
Release: 1%{?dist}
Summary: PADMATRIX (FM-1_751) — 1-to-4 layer morphing atmospheric pad & chord generator for M-VAVE FM-1: Analog SuperSaw/PWM, Crystal FM, 8-frame Formant Wavetable & Velvet Shimmer layers modulated by 4 vector/random LFOs, Live/Step/Arp keyboard recording with [USER] lock + INSPIRE polish, 4+4 mutators…
License: GPL-3.0
URL: https://github.com/guilhermeprimata/padmatrix
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/padmatrix-1.1.0.fwsc

%description
PADMATRIX (FM-1_751) — 1-to-4 layer morphing atmospheric pad & chord generator for M-VAVE FM-1: Analog SuperSaw/PWM, Crystal FM, 8-frame Formant Wavetable & Velvet Shimmer layers modulated by 4 vector/random LFOs, Live/Step/Arp keyboard recording with [USER] lock + INSPIRE polish, 4+4 mutators…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Fri Jan 01 2027 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Fri Jan 01 2027-1