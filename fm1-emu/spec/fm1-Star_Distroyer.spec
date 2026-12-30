# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Star_Distroyer.webp

Name: fm1-Star_Distroyer
Version: 0.5.8
Release: 1.beta%{?dist}
Summary: A starship FM synth: sixteen oscillators morphed on an X/Y field, a morphing resonator, multiband destruction, a delay, a tape looper and a plate reverb. 30 patches in MONO, DUO or POLY, a two-track step sequencer with chords and song mode, a random looping modulator and an arpeggiator.
License: GPL-3.0
URL: https://github.com/joakimskurk/fm1stardistroyer
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/stardistroyer-0.5.8-beta.fwsc

%description
A starship FM synth: sixteen oscillators morphed on an X/Y field, a morphing resonator, multiband destruction, a delay, a tape looper and a plate reverb. 30 patches in MONO, DUO or POLY, a two-track step sequencer with chords and song mode, a random looping modulator and an arpeggiator.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.5.8-1.beta
- update to Wed Dec 30 2026-1