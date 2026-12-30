# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MONSUN.webp

Name: fm1-MONSUN
Version: 0.3.0
Release: 1%{?dist}
Summary: A mono synth after the Dreadbox Typhon: a WAVE knob that fades through oscillator combinations up to FM, a 24 dB ladder filter, three modulators with several destinations each, distortion, chorus/ensemble/flanger, delay and reverbs, a 32-step sequencer and STORM for width.
License: MPL-2.0
URL: https://github.com/swtdr34mz-afk/MONSUN
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/monsun-0.3.0.fwsc

%description
A mono synth after the Dreadbox Typhon: a WAVE knob that fades through oscillator combinations up to FM, a 24 dB ladder filter, three modulators with several destinations each, distortion, chorus/ensemble/flanger, delay and reverbs, a 32-step sequencer and STORM for width.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3.0-1
- update to Wed Dec 30 2026-1