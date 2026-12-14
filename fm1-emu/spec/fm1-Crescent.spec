# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Crescent
Version: 1.1.0
Release: 1%{?dist}
Summary: OP-1 and Elektron-inspired poly synth with custom live visuals: 24 Plaity (Plaits) engines, Ringy (Rings), flash sampler, 64-slot preset bank, self-oscillating overdrive filter, ADSR & vactrol Gate, dual stereo FX (Cloudy, Beady, Ringy, Tape Delay, Ring Mod, Ping Pong, Distort), 64-step chord…
License: MPL-2.0
URL: https://github.com/dr-saff/crescent
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/crescent-1.1.0.fwsc

%description
OP-1 and Elektron-inspired poly synth with custom live visuals: 24 Plaity (Plaits) engines, Ringy (Rings), flash sampler, 64-slot preset bank, self-oscillating overdrive filter, ADSR & vactrol Gate, dual stereo FX (Cloudy, Beady, Ringy, Tape Delay, Ring Mod, Ping Pong, Distort), 64-step chord…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Mon Dec 14 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Mon Dec 14 2026-1