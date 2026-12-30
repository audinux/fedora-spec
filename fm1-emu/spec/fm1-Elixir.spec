# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Elixir.webp

Name: fm1-Elixir
Version: 1.7.1
Release: 1%{?dist}
Summary: Deep drum synth and sequencer that ports the Erica Synths LXR-02 and adds 22 more sound engines, generative sequencing, extensive randomization & modulation, live performance tricks, MIDI control of 300 parameters with Launchpad and Launch Control maps (see website), and 8-channel USB audio.
License: GPL-3.0
URL: https://github.com/dmajka/elixir
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/elixir-1.7.1.fwsc

%description
Deep drum synth and sequencer that ports the Erica Synths LXR-02 and adds 22 more sound engines, generative sequencing, extensive randomization & modulation, live performance tricks, MIDI control of 300 parameters with Launchpad and Launch Control maps (see website), and 8-channel USB audio.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.7.1-1
- update to Wed Dec 30 2026-1