# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OG_Synth.webp

Name: fm1-OG_Synth
Version: 3.3.0
Release: 1%{?dist}
Summary: A synth firmware for sound design: 20 engines (FM, VA, wavetable, vector, phase distortion, physical modelling, formant, sampler, drums), 30 effects, 4 tracks at once, arpeggiator, sequencer and MIDI learn. Installs and updates from the browser.
License: MPL-2.0
URL: https://github.com/mikejohnsonbeats/OG-Synth-source
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://github.com/mikejohnsonbeats/OG-Synth-source/releases/download/v3.3.0/ogs-3.3.0.fwsc

%description
A synth firmware for sound design: 20 engines (FM, VA, wavetable, vector, phase distortion, physical modelling, formant, sampler, drums), 30 effects, 4 tracks at once, arpeggiator, sequencer and MIDI learn. Installs and updates from the browser.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 3.3.0-1
- update to Wed Dec 30 2026-1