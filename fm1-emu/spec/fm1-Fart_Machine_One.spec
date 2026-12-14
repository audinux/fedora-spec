# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer

Name: fm1-Fart_Machine_One
Version: 1.1.0
Release: 1%{?dist}
Summary: A questionable musical instrument: ten artisanal farts, reverb, delay and a sixteen-step sequencer.
License: GPL-3.0
URL: https://github.com/adamcharleswilsonmusic-code/Fart-Machine-One
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/fart-1.1.0.fwsc

%description
A questionable musical instrument: ten artisanal farts, reverb, delay and a sixteen-step sequencer.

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