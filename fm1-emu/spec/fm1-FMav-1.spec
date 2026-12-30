# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-FMav-1.webp

Name: fm1-FMav-1
Version: 0.6.4
Release: 1%{?dist}
Summary: A semi-modular mono synth: VCO, self-oscillating 4-pole ladder filter, LFO, ADSR, VCA, wave folder, S+H, mixer and a patchbay with normals and dummy plugs. Four tracks on their own MIDI channels, MIDI clock sync, arpeggiator, chorus, delay and reverb, 90 sounds. Made for blind players too.
License: GPL-3.0
URL: https://github.com/wootr0p/fmav1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fmav1-0.6.4.fwsc

%description
A semi-modular mono synth: VCO, self-oscillating 4-pole ladder filter, LFO, ADSR, VCA, wave folder, S+H, mixer and a patchbay with normals and dummy plugs. Four tracks on their own MIDI channels, MIDI clock sync, arpeggiator, chorus, delay and reverb, 90 sounds. Made for blind players too.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.6.4-1
- update to Wed Dec 30 2026-1