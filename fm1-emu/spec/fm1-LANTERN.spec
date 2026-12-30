# Status: active
# Tag: Firmware, Groove
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-LANTERN.webp

Name: fm1-LANTERN
Version: 0.1
Release: 1%{?dist}
Summary: A cozy-cyberpunk groovebox: six tracks (synthesized drums and five instruments), eight sections with a song chain, live recording, step painting, chords and an arp. VA, FM and string voices, reverb and tape echo, all over a pixel-art night alley.
License: GPL-3.0
URL: https://github.com/PhillipAmend/lantern
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/lantern-0.1.fwsc

%description
A cozy-cyberpunk groovebox: six tracks (synthesized drums and five instruments), eight sections with a song chain, live recording, step painting, chords and an arp. VA, FM and string voices, reverb and tape echo, all over a pixel-art night alley.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1-1
- update to Wed Dec 30 2026-1