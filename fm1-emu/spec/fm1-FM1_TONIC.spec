# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FM1_TONIC.webp

Name: fm1-FM1_TONIC
Version: 1.9.13
Release: 1%{?dist}
Summary: A Microtonic-style drum machine for the FM-1, nothing sampled: eight tracks with their own sound engine, step sequencer with p-locks and chance, patterns, song mode, reverb, delay, sidechain, MIDI and CC. Try it in your browser first.
License: GPL-3.0
URL: https://github.com/luigirossi-music/fm1-tonic
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fm1tonic-1.9.13.fwsc

%description
A Microtonic-style drum machine for the FM-1, nothing sampled: eight tracks with their own sound engine, step sequencer with p-locks and chance, patterns, song mode, reverb, delay, sidechain, MIDI and CC. Try it in your browser first.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9.13-1
- update to Wed Dec 30 2026-1