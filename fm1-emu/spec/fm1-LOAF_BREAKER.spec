# Status: active
# Tag: Firmware, Drum
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LOAF_BREAKER.webp

Name: fm1-LOAF_BREAKER
Version: 1.0.1
Release: 1%{?dist}
Summary: A hardcore kick synthesizer powerhouse and a breakbeat and loop chopper (based on CHOPPAH): build a kick from its sub to its dirt, twenty memories; chop breaks and your own loops; 64 patterns, chains, drops, drums, effects, a tutorial. On its site: a VST, backup, 130+ breaks, any loop of yours.
License: MPL-2.0
URL: https://github.com/FLEXOR-R/loaf-breaker
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loafbreaker-1.0.1.fwsc

%description
A hardcore kick synthesizer powerhouse and a breakbeat and loop chopper (based on CHOPPAH): build a kick from its sub to its dirt, twenty memories; chop breaks and your own loops; 64 patterns, chains, drops, drums, effects, a tutorial. On its site: a VST, backup, 130+ breaks, any loop of yours.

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