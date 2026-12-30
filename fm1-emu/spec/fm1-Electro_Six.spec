# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Electro_Six.webp

Name: fm1-Electro_Six
Version: 1.0
Release: 1%{?dist}
Summary: Six-voice drum synth modeled after Waldorf Attack and Microtonic. Two oscillators per voice combine morphing wavetables, classic waveforms, FM, ring modulation and noise. Explore 72 sounds in 12 kits with matching grooves, roll new sounds with Random and record eight channels over USB.
License: GPL-3.0
URL: https://github.com/hexcode-records/Electro-SIx
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/electrosix-1.0.fwsc

%description
Six-voice drum synth modeled after Waldorf Attack and Microtonic. Two oscillators per voice combine morphing wavetables, classic waveforms, FM, ring modulation and noise. Explore 72 sounds in 12 kits with matching grooves, roll new sounds with Random and record eight channels over USB.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0-1
- update to Wed Dec 30 2026-1