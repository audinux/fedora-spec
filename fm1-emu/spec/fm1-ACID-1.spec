# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ACID-1.webp

Name: fm1-ACID-1
Version: 0.3
Release: 1%{?dist}
Summary: A TB-303 style bass line machine. The 16 white keys are the 16 steps: each tap makes a note, a slide or an accent. Turn cutoff, resonance, env mod, decay and accent live, add a RAT style distortion, dub delay and hall, chain 16 patterns, or let one key combination write you a new line.
License: GPL-3.0
URL: https://github.com/seppolanden-debug/303
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/acid1-0.3.fwsc

%description
A TB-303 style bass line machine. The 16 white keys are the 16 steps: each tap makes a note, a slide or an accent. Turn cutoff, resonance, env mod, decay and accent live, add a RAT style distortion, dub delay and hall, chain 16 patterns, or let one key combination write you a new line.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Thu Dec 31 2026 Yann Collette <ycollette.nospam@free.fr> - 0.3-1
- update to Thu Dec 31 2026-1