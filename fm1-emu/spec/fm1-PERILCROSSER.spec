# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-PERILCROSSER.webp

Name: fm1-PERILCROSSER
Version: 1.1.0
Release: 1%{?dist}
Summary: Piano practice on the FM-1: scales, arpeggios and left-hand progressions with printed fingering, an endless Scale Flow staff in nine patterns, a live Chord ID, key lights and a judge that teaches. Twelve keys, four shapes, four levels of help, a metronome to 600.
License: MPL-2.0
URL: https://github.com/PerilCrosser/perilcrosser-fm1/discussions
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/perilcrosser-1.1.0.fwsc

%description
Piano practice on the FM-1: scales, arpeggios and left-hand progressions with printed fingering, an endless Scale Flow staff in nine patterns, a live Chord ID, key lights and a judge that teaches. Twelve keys, four shapes, four levels of help, a metronome to 600.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.1.0-1
- update to Wed Dec 30 2026-1