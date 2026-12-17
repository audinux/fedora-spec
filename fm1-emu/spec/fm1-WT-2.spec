# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-WT-2.webp

Name: fm1-WT-2
Version: 40
Release: 1%{?dist}
Summary: Wavetable synth for the FM-1: two wavetable oscillators with unison and warp, sub and noise, two filters, three envelopes, two LFOs with drawable shapes, an 8-slot mod matrix, effects, a step sequencer and an arpeggiator. Open source.
License: GPL-3.0
URL: https://github.com/DedrichVonDorn/WT-2
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/wt2-40.fwsc

%description
Wavetable synth for the FM-1: two wavetable oscillators with unison and warp, sub and noise, two filters, three envelopes, two LFOs with drawable shapes, an 8-slot mod matrix, effects, a step sequencer and an arpeggiator. Open source.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 40-1
- update to Thu Dec 17 2026-1