# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Strom.webp

Name: fm1-Strom
Version: 1.0
Release: 1%{?dist}
Summary: An electronic drone synth. Four layers, each a held chord of up to four notes on one of nine synthetic engines, into dirt, filter, delay and a long reverb. 32 scenes that glide into each other, freeze, mutate, and space pictures that change with the scene. No sequencer, no drums.
License: MPL-2.0
URL: https://github.com/Starlanced/strom-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/strom-1.0.fwsc

%description
An electronic drone synth. Four layers, each a held chord of up to four notes on one of nine synthetic engines, into dirt, filter, delay and a long reverb. 32 scenes that glide into each other, freeze, mutate, and space pictures that change with the scene. No sequencer, no drums.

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