# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-SurgeFM.webp

Name: fm1-SurgeFM
Version: 1.0
Release: 1.beta%{?dist}
Summary: Surge XT's synth engine on the FM-1. Two scenes, three oscillators a voice, Surge's filters, envelopes, 12 LFOs, modulation and 16 effect slots. It has 50 Surge patches built in, 60 slots for your own, an arpeggiator and a note sequencer, and it loads Surge patches from your computer.
License: GPL-3.0
URL: https://github.com/bitmat1/Surgefm
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/surgefm-1.0-beta.fwsc

%description
Surge XT's synth engine on the FM-1. Two scenes, three oscillators a voice, Surge's filters, envelopes, 12 LFOs, modulation and 16 effect slots. It has 50 Surge patches built in, 60 slots for your own, an arpeggiator and a note sequencer, and it loads Surge patches from your computer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1.beta
- update to Wed Dec 30 2026-1