# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SEBASTIAN.webp

Name: fm1-SEBASTIAN
Version: 0.4.5
Release: 1%{?dist}
Summary: Sebastian turns the FM-1 into a binaural hybrid polysynth: six stereo voices of two engines each, Super wavetables, a 24 dB ladder, chords per sound (Vangelis-style voicings or your own), an arpeggiator, a 16-step sequencer and twenty sounds after the 80s film scores.
License: MIT
URL: https://github.com/Choom-engineering/JFM-SEBASTIAN
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sebastian-0.4.5.fwsc

%description
Sebastian turns the FM-1 into a binaural hybrid polysynth: six stereo voices of two engines each, Super wavetables, a 24 dB ladder, chords per sound (Vangelis-style voicings or your own), an arpeggiator, a 16-step sequencer and twenty sounds after the 80s film scores.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.4.5-1
- update to Wed Dec 30 2026-1