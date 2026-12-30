# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Evenkeel_FM1.webp

Name: fm1-Evenkeel_FM1
Version: 0.9.27
Release: 1%{?dist}
Summary: A six-operator FM and sample synth for the FM-1: FM and sample voices, multis and effects, model synths (analog, morph, drums and more), filter and mix pages, a mod matrix with tempo LFOs and step lanes in each voice (MIDI clock in), and PLAY: hold, an arpeggiator, a Turing machine, a Markov chain…
License: AGPL-3.0
URL: https://github.com/BestChickCorea/evenkeel-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/evenkeelfm1-0.9.27.fwsc

%description
A six-operator FM and sample synth for the FM-1: FM and sample voices, multis and effects, model synths (analog, morph, drums and more), filter and mix pages, a mod matrix with tempo LFOs and step lanes in each voice (MIDI clock in), and PLAY: hold, an arpeggiator, a Turing machine, a Markov chain…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9.27-1
- update to Wed Dec 30 2026-1