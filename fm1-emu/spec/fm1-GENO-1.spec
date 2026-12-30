# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-GENO-1.webp

Name: fm1-GENO-1
Version: 18
Release: 1.pre2%{?dist}
Summary: GENO-1 is a Synplant-inspired genetic synth for the FM‑1. Grow 12 variations from a single sound, replant the one you can’t stop playing, then shape your new seed with 48 editable genes. Give it a pulse with the arpeggiator or write a 64-step phrase that answers itself.
License: GPL-3.0
URL: https://github.com/cybrcafe/geno-1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/geno1-18-pre2.fwsc

%description
GENO-1 is a Synplant-inspired genetic synth for the FM‑1. Grow 12 variations from a single sound, replant the one you can’t stop playing, then shape your new seed with 48 editable genes. Give it a pulse with the arpeggiator or write a 64-step phrase that answers itself.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 18-1.pre2
- update to Wed Dec 30 2026-1