# Status: active
# Tag: Synthesizer, Firmware
# Type: FM1
# Category: Synthesizer
# fm1-DFD_ACID_ENGINE.webp

Name: fm1-DFD_ACID_ENGINE
Version: 1.8.2
Release: 1.da2.r14%{?dist}
Summary: Acid and dirty electro on the FM-1, now with drums. One squelching voice plays epic 16-step riffs from the web generator over HOUSE, TECHNO, BREAKS, ELECTRO or RAVE beats (ARP). 16 styles, 19 sounds, GENERATE, MUTATE, DNA LOCK and a DIRTY page with filth, pump and zap. Turn CUT and RES: it screams.
License: GPL-3.0
URL: https://github.com/drophlex/DFD-ACID-ENGINE
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/dfdacidengine-1.8.2-da2-r14.fwsc

%description
Acid and dirty electro on the FM-1, now with drums. One squelching voice plays epic 16-step riffs from the web generator over HOUSE, TECHNO, BREAKS, ELECTRO or RAVE beats (ARP). 16 styles, 19 sounds, GENERATE, MUTATE, DNA LOCK and a DIRTY page with filth, pump and zap. Turn CUT and RES: it screams.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 17 2026 Yann Collette <ycollette.nospam@free.fr> - 1.8.2-1.da2.r14
- update to Thu Dec 17 2026-1