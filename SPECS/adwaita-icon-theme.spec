%global adwlegacy_ver 46.2
%global tarball_version %%(echo %{version} | tr '~' '.')

Name:           adwaita-icon-theme
Version:        49.0
Release:        1%{?dist}
Summary:        Adwaita icon theme / Тема иконок Adwaita

License:        LGPL-3.0-only OR CC-BY-SA-3.0
URL:            https://gitlab.gnome.org/GNOME/adwaita-icon-theme
Source0:        https://download.gnome.org/sources/%{name}/49/%{name}-%{tarball_version}.tar.xz

Packager:       ООО "НАЙС СОФТ ГРУПП" 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://niceos.ru/package/%{name}

BuildArch:      noarch

BuildRequires:  meson
BuildRequires:  gtk4

Requires:       adwaita-cursor-theme = %{version}-%{release}
Requires:       %{name}-legacy >= %{adwlegacy_ver}

%description
This package contains the Adwaita icon theme used by the GNOME desktop.

%description -l ru
Пакет содержит тему иконок Adwaita, используемую рабочим столом GNOME.

%package -n     adwaita-cursor-theme
Summary:        Adwaita cursor theme / Тема курсоров Adwaita

%description -n adwaita-cursor-theme
The adwaita-cursor-theme package contains a modern set of cursors originally
designed for the GNOME desktop.

%description -n adwaita-cursor-theme -l ru
Пакет adwaita-cursor-theme содержит современный набор курсоров, изначально
разработанный для рабочего стола GNOME.

%package        devel
Summary:        Development files for %{name} / Файлы разработки для %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-legacy-devel >= %{adwlegacy_ver}

%description    devel
The %{name}-devel package contains the pkgconfig file for
developing applications that use %{name}.

%description    devel -l ru
Пакет %{name}-devel содержит файл pkgconfig для разработки приложений,
использующих %{name}.

%prep
%autosetup -p1 -n %{name}-%{tarball_version}

%build
%meson
%meson_build

%install
%meson_install
rm -rf %{buildroot}%{_datadir}/licenses/%{name}
touch %{buildroot}%{_datadir}/icons/Adwaita/.icon-theme.cache

%transfiletriggerin -- %{_datadir}/icons/Adwaita
gtk-update-icon-cache --force %{_datadir}/icons/Adwaita &>/dev/null || :

%transfiletriggerpostun -- %{_datadir}/icons/Adwaita
gtk-update-icon-cache --force %{_datadir}/icons/Adwaita &>/dev/null || :

%files
%license COPYING*
%dir %{_datadir}/icons/Adwaita/
%{_datadir}/icons/Adwaita/16x16/
%{_datadir}/icons/Adwaita/scalable/
%{_datadir}/icons/Adwaita/symbolic/
%{_datadir}/icons/Adwaita/index.theme
%ghost %{_datadir}/icons/Adwaita/.icon-theme.cache

%files -n adwaita-cursor-theme
%license COPYING*
%dir %{_datadir}/icons/Adwaita/
%{_datadir}/icons/Adwaita/cursors/

%files devel
%{_datadir}/pkgconfig/adwaita-icon-theme.pc

%changelog
* Mon Feb 02 2026 NiceOS Team <niceos@ncsgp.ru> - 49.0-1
- Первая сборка для НАЙС.ОС
