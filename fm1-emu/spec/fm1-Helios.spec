# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Helios.webp

Name: fm1-Helios
Version: 1.7
Release: 1%{?dist}
Summary: Turns the M-VAVE FM-1 into a fat analog-style monosynth, bass and drone machine — dedicating both CPU cores to one massive paraphonic voice. Wavefolding & phase distortion, 6 filters (24 dB ladder, 18 dB diode, BP, notch), ADAA drive, bipolar feedback, stereo tape echo with self-oscillation, and…
License: GPL-3.0
URL: https://github.com/starmojo/Helios
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/helios-1.7.fwsc

%description
Turns the M-VAVE FM-1 into a fat analog-style monosynth, bass and drone machine — dedicating both CPU cores to one massive paraphonic voice. Wavefolding & phase distortion, 6 filters (24 dB ladder, 18 dB diode, BP, notch), ADAA drive, bipolar feedback, stereo tape echo with self-oscillation, and…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Sat Jan 02 2027 Yann Collette <ycollette.nospam@free.fr> - 1.7-1
- update to Sat Jan 02 2027-1