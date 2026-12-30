# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-MB-1.webp

Name: fm1-MB-1
Version: 0.25.1
Release: 1%{?dist}
Summary: An aggressive monophonic virtual analog synth after the Arturia MiniBrute: Ultrasaw, PWM square, Metalizer triangle, sub and noise into a resonant multimode filter with Brute Factor. Two envelopes, LFO, arpeggiator, 64-step sequencer, five effects and 128 patch slots.
License: MIT
URL: https://github.com/leonardolopezchavira/minibrute-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mb1-0.25.1.fwsc

%description
An aggressive monophonic virtual analog synth after the Arturia MiniBrute: Ultrasaw, PWM square, Metalizer triangle, sub and noise into a resonant multimode filter with Brute Factor. Two envelopes, LFO, arpeggiator, 64-step sequencer, five effects and 128 patch slots.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.25.1-1
- update to Wed Dec 30 2026-1