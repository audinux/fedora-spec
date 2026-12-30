# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-nullwave_fm1.webp

Name: fm1-nullwave_fm1
Version: 1.0.0
Release: 1%{?dist}
Summary: Six equal channels, no fixed drum track: two kits, six synths or any mix. Every channel loops its own 1 to 8 bars, so phrases and polyrhythms layer freely. Launch scenes live and chain them into songs. Every sound level-matched; sounds, songs and full backups in the browser editor.
License: MPL-2.0
URL: https://github.com/nullwave-cc/fm1
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/nullwavefm1-1.0.0.fwsc

%description
Six equal channels, no fixed drum track: two kits, six synths or any mix. Every channel loops its own 1 to 8 bars, so phrases and polyrhythms layer freely. Launch scenes live and chain them into songs. Every sound level-matched; sounds, songs and full backups in the browser editor.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.0.0-1
- update to Wed Dec 30 2026-1