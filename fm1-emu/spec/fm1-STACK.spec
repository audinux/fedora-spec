# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-STACK.webp

Name: fm1-STACK
Version: 4.22
Release: 1.beta%{?dist}
Summary: Clock Anything. STACK is Maker Hip's own firmware for the FM-1: eight tracks, each one sound from 69 built-in sounds or a sample sent from the Burger Studio app, with DJ-style effects, a 3-band EQ, ENV, LFO, EDIT and ARP per track, a step sequencer of up to four 16-step pages (CHAIN or PAGE play)…
License: MPL-2.0
URL: https://github.com/perawoga2-coder/stack
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/stack-4.22-beta.fwsc

%description
Clock Anything. STACK is Maker Hip's own firmware for the FM-1: eight tracks, each one sound from 69 built-in sounds or a sample sent from the Burger Studio app, with DJ-style effects, a 3-band EQ, ENV, LFO, EDIT and ARP per track, a step sequencer of up to four 16-step pages (CHAIN or PAGE play)…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 4.22-1.beta
- update to Wed Dec 30 2026-1