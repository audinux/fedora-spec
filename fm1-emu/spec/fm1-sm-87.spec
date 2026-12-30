# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-sm-87.webp

Name: fm1-sm-87
Version: 0.1.8
Release: 1%{?dist}
Summary: A 1987 studio on the FM-1: an MMT-8 style sequencer with 100 parts and songs, an S700/X7000 style sampler that gets its samples over USB from Axs7, and an HR-16 style drum machine with 100 patterns, on one clock, through a MIDIVerb effect.
License: MPL-2.0
URL: https://github.com/rogerkl/sm-87
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/sm87-0.1.8.fwsc

%description
A 1987 studio on the FM-1: an MMT-8 style sequencer with 100 parts and songs, an S700/X7000 style sampler that gets its samples over USB from Axs7, and an HR-16 style drum machine with 100 patterns, on one clock, through a MIDIVerb effect.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.8-1
- update to Wed Dec 30 2026-1