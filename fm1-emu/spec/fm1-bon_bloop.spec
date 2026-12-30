# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-bon_bloop.webp

Name: fm1-bon_bloop
Version: 1.0.2
Release: 1%{?dist}
Summary: A groovebox firmware built on SLOOP: three synth tracks and drums, a step sequencer and song mode. Hold ENV for a synth mode with three wavetable oscillators. Parallel FX, an EQ and a soft clipper on every track, the scale lit on the keys, and notes that end where you let go.
License: GPL-3.0
URL: https://github.com/henribon/bonbloop
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bonbloop-1.0.2.fwsc

%description
A groovebox firmware built on SLOOP: three synth tracks and drums, a step sequencer and song mode. Hold ENV for a synth mode with three wavetable oscillators. Parallel FX, an EQ and a soft clipper on every track, the scale lit on the keys, and notes that end where you let go.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.2-1
- update to Wed Dec 30 2026-1