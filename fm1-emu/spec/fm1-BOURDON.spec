# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BOURDON.webp

Name: fm1-BOURDON
Version: 0.42
Release: 1%{?dist}
Summary: A drone instrument: five voices in ten styles, a kick drum and its sequencer, twelve LFOs, delay, reverb, compressor. New in V0.42: the sound uses both cores of the FM-1, with about 40 % less load on a full patch, and REED is a phase distortion voice. Does it run well on yours? Tell me on GitHub.
License: GPL-3.0
URL: https://github.com/kevinsint/bourdon
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bourdon-0.42.fwsc

%description
A drone instrument: five voices in ten styles, a kick drum and its sequencer, twelve LFOs, delay, reverb, compressor. New in V0.42: the sound uses both cores of the FM-1, with about 40 % less load on a full patch, and REED is a phase distortion voice. Does it run well on yours? Tell me on GitHub.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.42-1
- update to Wed Dec 30 2026-1