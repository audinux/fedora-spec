# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Clair_Piano.webp

Name: fm1-Clair_Piano
Version: 1.0.1
Release: 1%{?dist}
Summary: A tap-played modern Pianola for the FM-1. Pick from 87 classic piano rolls and tap any key to perform every phrase at your own rhythm and touch — or hit PLAY and punch in live Pocket-Operator-style tempo, repeat, and in-key pianist flourish FX on the keys. Toggle off anytime for Basic Piano.
License: MPL-2.0
URL: https://github.com/tokumine/fm1-claire-piano
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/clairpiano-1.0.1.fwsc

%description
A tap-played modern Pianola for the FM-1. Pick from 87 classic piano rolls and tap any key to perform every phrase at your own rhythm and touch — or hit PLAY and punch in live Pocket-Operator-style tempo, repeat, and in-key pianist flourish FX on the keys. Toggle off anytime for Basic Piano.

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