# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LOOPHEADS.webp

Name: fm1-LOOPHEADS
Version: 0.1.3
Release: 1%{?dist}
Summary: A four-tape looper and physical-modeling synth for the FM-1. Record and overdub independent note loops, reshape them with scales and live transpose, and let notes fade with Memory Leak. Each tape has its own sound, with shared delay and reverb.
License: GPL-3.0
URL: https://github.com/jaak-stjaaques/LOOPHEADS-public
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/loopheads-0.1.3.fwsc

%description
A four-tape looper and physical-modeling synth for the FM-1. Record and overdub independent note loops, reshape them with scales and live transpose, and let notes fade with Memory Leak. Each tape has its own sound, with shared delay and reverb.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.3-1
- update to Wed Dec 30 2026-1