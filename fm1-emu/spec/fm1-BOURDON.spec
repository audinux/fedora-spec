# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# fm1-BOURDON.webp

Name: fm1-BOURDON
Version: 0.41
Release: 1%{?dist}
Summary: A drone instrument for the FM-1. Five voices, each with a style, a feedback loop and a VCA, twelve envelopes, and a kick drum with its own sequencer that can duck them. Twelve LFOs with steps and loops, three disruptors (noise, chop, ring), and a mixer, delay, reverb, DJ filter and compressor…
License: GPL-3.0
URL: https://github.com/kevinsint/bourdon
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bourdon-0.41.fwsc

%description
A drone instrument for the FM-1. Five voices, each with a style, a feedback loop and a VCA, twelve envelopes, and a kick drum with its own sequencer that can duck them. Twelve LFOs with steps and loops, three disruptors (noise, chop, ring), and a mixer, delay, reverb, DJ filter and compressor…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 0.41-1
- update to Thu Dec 17 2026-1