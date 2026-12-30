# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-RAKT.webp

Name: fm1-RAKT
Version: 0.1.8
Release: 1%{?dist}
Summary: Pick a style and generate a band in one press. Chords, bass, drums and melody stay in sync and play off each other. In GLO Live, use the keys to solo parts, cue fills and drops, and play effects over the groove.
License: GPL-3.0
URL: https://github.com/chasedeanda/rakt-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/rakt-0.1.8.fwsc

%description
Pick a style and generate a band in one press. Chords, bass, drums and melody stay in sync and play off each other. In GLO Live, use the keys to solo parts, cue fills and drops, and play effects over the groove.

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