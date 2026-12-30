# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-mellodron.webp

Name: fm1-mellodron
Version: 1.0.1
Release: 1%{?dist}
Summary: A tape-inspired ambient instrument for the M-VAVE FM-1. Layer Flute, Strings and Choir, shape them with tape effects, granular delay and reverbs, and perform with an arpeggiator and sequencer.
License: GPL-3.0
URL: https://github.com/eduskii/mellodron
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/mellodron-1.0.1.fwsc

%description
A tape-inspired ambient instrument for the M-VAVE FM-1. Layer Flute, Strings and Choir, shape them with tape effects, granular delay and reverbs, and perform with an arpeggiator and sequencer.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.1-1
- update to Wed Dec 30 2026-1