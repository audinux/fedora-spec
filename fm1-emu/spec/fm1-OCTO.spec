# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-OCTO.webp

Name: fm1-OCTO
Version: 0.9
Release: 1%{?dist}
Summary: An eight-track groovebox with drums and synths in one. Up to 64 steps a track, sound changes on single steps, an arpeggiator, live effects you can record, 16 clips and a song mode, on big, clear pages. An octopus dances to your eight tracks.
License: MPL-2.0
URL: https://github.com/Chamete/octo-fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/octo-0.9.fwsc

%description
An eight-track groovebox with drums and synths in one. Up to 64 steps a track, sound changes on single steps, an arpeggiator, live effects you can record, 16 clips and a song mode, on big, clear pages. An octopus dances to your eight tracks.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.9-1
- update to Wed Dec 30 2026-1