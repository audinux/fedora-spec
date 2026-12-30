# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-ETHER.webp

Name: fm1-ETHER
Version: 1.9
Release: 1%{?dist}
Summary: ETHER turns the M-VAVE FM-1 into a string machine inspired by the Waldorf Streichfett. Play sweeping Strings and expressive Solo tones in layers or across a keyboard split, with 14 shared voices, chord mode, and 128 factory presets.
License: GPL-3.0
URL: https://github.com/lelacnoir-lab/Ether-FM1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/ether-1.9.fwsc

%description
ETHER turns the M-VAVE FM-1 into a string machine inspired by the Waldorf Streichfett. Play sweeping Strings and expressive Solo tones in layers or across a keyboard split, with 14 shared voices, chord mode, and 128 factory presets.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9-1
- update to Wed Dec 30 2026-1